
$(document).ready(function() {
    
    $(document).on('click', '.like-btn', function(e) {
        e.preventDefault();
        var btn = $(this);
        var postId = btn.data('post-id');
        
        $.ajax({
            url: '/ajax/like/',
            method: 'POST',
            data: {
                'post_id': postId,
                'csrfmiddlewaretoken': $('input[name="csrfmiddlewaretoken"]').val() || '{{ csrf_token }}'
            },
            success: function(data) {
                var icon = btn.find('i');
                var count = btn.find('.like-count');
                if (data.liked) {
                    icon.removeClass('bi-heart').addClass('bi-heart-fill');
                    btn.addClass('liked');
                } else {
                    icon.removeClass('bi-heart-fill').addClass('bi-heart');
                    btn.removeClass('liked');
                }
                count.text(data.likes_count);
            }
        });
    });

    
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);

});



function updateNotificationCount() {
    $.ajax({
        url: '/api/notification-count/',
        method: 'GET',
        success: function(data) {
            var badge = $('.notification-badge');
            if (data.count > 0) {
                badge.text(data.count).show();
            } else {
                badge.hide();
            }
        },
        error: function() {
            
        }
    });
}


$(document).ready(function() {
    updateNotificationCount();
    setInterval(updateNotificationCount, 30000);
});